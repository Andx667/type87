# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

<!-- `hemtt publish` looks up the entry whose heading exactly
matches the current project version (see .hemtt/project.toml's
[version] / addons/main/script_version.hpp) -- so before publishing,
rename "[Unreleased]" below to "[X.Y.Z] - YYYY-MM-DD" matching that
version, and start a fresh empty [Unreleased] section above it. -->

## [Unreleased]

## [1.0.2] - 2026-12-09

### Fixed

* Type 87 - Fix the gunner's helmet showing through the turret roof when turned in by Andx
* Type 87 - Fix most of the vehicle always looking shadowed, even in full sun by Andx
* Type 87 - Fix the driver's hatch and rear deck parts turning with the turret by Andx
* Type 87 - Fix seeing the hull through the gaps around the gun mount by Andx

## [1.0.1] - 2026-12-07

### Changed

* Type 87 - Change the driver and both observers to sit in the hull instead of at the vehicle's centre by Andx

### Fixed

* Type 87 - Fix the missing engine sound: the engine and tyres now sound like the Gorgon's by Andx
* Type 87 - Fix the antennas on the turret staying behind when the turret turns by Andx

## [1.0.0] - 2026-12-04

### Added

* Type 87 - Add the Type 87 RCV for BLUFOR (faction JGSDF): 6x6 armoured car with a 25 mm Oerlikon KBA, coaxial machine gun, smoke launchers and a crew of five, with the real vehicle's 1987 sights and no fire control by Andx
* Type 87 - Add the Type 87 RCV Kai, a fictional modernized version with thermal sights, fire control, stabilisation, missile warning, sensors, datalink, GPS, a driver's compass and a rear view camera by Andx
* Type 87 - Add hideable jerry cans and shovel, with ACE actions to take them off by Andx
* Type 87 - Add hideable axe, pick, long bars, antennas, mirrors and headlight guards by Andx
* Type 87 - Add paint schemes: JGSDF without markings, US woodland, green and desert by Andx
* Type 87 - Add a damage model like the Gorgon's: armour plates that stop 7.62 mm from the front and sides, and separately damaged hull, engine, fuel tank, wheels, turret and gun by Andx
* Type 87 - Add MTS Enhanced support: players can put their map on the left side door or the front glacis by Andx
* Type 87 - Add ACE hunter-killer to the Kai: the commander can slew the gun onto their target by Andx
* Type 87 - Add ACRE2 support: crew intercom, two PRC-117F radios for the whole crew and an infantry phone at the rear by Andx
