# Migrations: Go, Rust, Android, iOS
<!-- Sources: https://github.com/golang-migrate/migrate/blob/master/cmd/migrate/README.md , https://github.com/pressly/goose , https://github.com/launchbadge/sqlx/blob/main/sqlx-cli/README.md , https://developer.android.com/training/data-storage/room/migrating-db-versions . Apple pages (Core Data, SwiftData) were not retrievable; those parts are (unverified). Checked 2026-12-17. -->
Find the tool the repo already uses and follow its file naming. Never edit a migration that has run in a shared environment; add a new one.

## Go
- **golang-migrate:** `migrate create -ext sql -dir db/migrations -seq <name>` writes paired `.up.sql`/`.down.sql` (`-seq` = numbered, default is timestamped; two equal timestamps give "duplicate migration version"). Apply: `migrate -path db/migrations -database "$DATABASE_URL" up [N]`. Lock wait defaults to 15 s (`-lock-timeout`).
- **goose:** `goose create <name> sql` makes a timestamped file; `-- +goose Up` is required once per file, `-- +goose Down` optional and after it; `-- +goose NO TRANSACTION` for statements that cannot run in a transaction (for example `CREATE INDEX CONCURRENTLY` on PostgreSQL); `StatementBegin/End` around bodies with semicolons. `goose up`, `goose down` (one step).
- Note the connection string comes from env, never into the file; run against a local or test database only.

## Rust
- **sqlx:** `sqlx migrate add -r <name>` (`-r` = reversible up/down pair), `sqlx migrate run`, `sqlx migrate revert`. With compile-time checked queries, `cargo sqlx prepare` writes `.sqlx/` metadata for offline builds; run `cargo sqlx prepare --check` in CI so metadata is not stale after a schema change; `SQLX_OFFLINE=true` forces offline builds.
- **diesel:** `diesel migration generate <name>`, `diesel migration run`, `diesel migration redo` ((unverified): not fetched; check `diesel --help`). `schema.rs` is regenerated: commit it.
- Do not edit an applied migration: sqlx stores checksums and refuses a changed file (practice, not re-fetched).

## Android (Room)
- Schema version in `@Database(version = N)`. Keep `exportSchema = true` and commit the exported JSON (set the directory with the Room Gradle plugin `schemaDirectory(...)` or the `room.schemaLocation` KSP/KAPT option); automated migrations need the schema of both versions.
- Simple changes: `autoMigrations = [AutoMigration(from = 1, to = 2)]`. Delete or rename of a table or column needs an `AutoMigrationSpec` with `@DeleteTable`, `@RenameTable`, `@DeleteColumn`, `@RenameColumn`. Complex changes (splitting a table): a manual `Migration(from, to)` added with `addMigrations(...)`; a manual one wins over an automated one for the same versions.
- Test with `MigrationTestHelper` (artifact `room-testing`; instrumented): `createDatabase(1)`, insert rows with SQL (DAOs expect the latest schema), `runMigrationsAndValidate(2, ...)`, then assert the data; also one test that walks all migrations.
- `fallbackToDestructiveMigration` deletes all data when a path is missing: only with the owner's explicit acceptance. Artifact package names changed across Room major versions (the page shows `androidx.room3`): follow the version in the repo's `libs.versions.toml`.
- Toolchain upgrades: Android Gradle Plugin, Gradle, Kotlin and `compileSdk`/`targetSdk` move together; read the release notes for each before bumping.

## iOS
- **SwiftData (iOS 17+, (unverified) version from memory):** `VersionedSchema` types per version plus a `SchemaMigrationPlan` listing `schemas` and `stages`; lightweight stages for simple additive changes, custom stages with `willMigrate`/`didMigrate` for data transforms. Keep every old model version in the code.
- **Core Data:** add a new model version, set it current; lightweight migration (`NSMigratePersistentStoresAutomaticallyOption`, `NSInferMappingModelAutomaticallyOption`) for simple changes, a mapping model otherwise ((unverified): from memory).
- Test on a copy of a real store written by the previous app version; there is no "down" migration on devices, so ship expand-then-contract across two releases.
