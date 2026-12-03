# Class diagrams

GitHub renders the Mermaid blocks below as diagrams.

## Current state

```mermaid
classDiagram
    direction TB

    class Sprite {
        <<pygame>>
        kill()
        alive()
    }

    class CircleShape {
        position
        velocity
        radius
        update(dt)
        draw(screen, offset)
        screen_position(offset)
        collides_with(other)
    }

    class Player {
        facing
        bounds
        weapons
        health
        max_health
        line_width
        update(dt)
        draw(screen, offset)
        draw_shape(surface, center, scale)
        draw_health(surface, center, scale)
        draw_debug(screen, offset)
        take_damage(amount, source)
        heal(amount)
        get_corners(center, scale, inradius)
        get_front_points(center, scale, outer, thickness, length)
        get_segment_points(center, scale, i, inset)
        get_health_colors(is_filled)
        get_facing(keys)
        move(dt)
    }

    class Bullet {
        target
        target_position
        damage
        update(dt)
        draw(screen, offset)
    }

    class Enemy {
        containers
        position
        shape
        health
        collides_with(other)
        take_damage(amount, source)
        die()
    }

    class Bit {
        target
        push_radius
        update(dt)
        draw(screen, offset)
    }

    class Map {
        containers
        position
        shape
        draw(screen, offset)
        get_rect()
    }

    class Circle {
        radius
        collides_with(position, other)
    }

    class Rectangle {
        width
        height
        get_rect(position)
        collides_with(position, other)
    }

    class Hexagon {
        radius
        corners
        collides_with(position, other)
    }

    class Weapon {
        owner
        cooldown
        damage
        range
        projectile_count
        targets
        timer
        update(dt)
        update_cooldown(dt)
        select_targets()
        fire(targets_in_order)
        draw_debug(screen, offset)
    }

    class Spawner {
        enemy_class
        target
        interval
        spawn_timer
        update(dt)
    }

    class Camera {
        position
        center
        bounds
        follow(target)
        offset()
    }

    class Grid {
        bounds
        cells
        glyphs
        draw(screen, offset)
        generate()
    }

    Sprite <|-- CircleShape
    Sprite <|-- Map
    Sprite <|-- Enemy
    Sprite <|-- Spawner
    CircleShape <|-- Player
    CircleShape <|-- Bullet
    Enemy <|-- Bit

    Enemy *-- Rectangle : shape
    Map *-- Rectangle : shape
    Player o-- Weapon : weapons
    Weapon ..> Bullet : creates
    Weapon --> Enemy : targets
    Bullet --> Enemy : target
    Bit --> Player : target
    Spawner ..> Bit : creates
    Camera --> Map : bounds
    Grid --> Map : bounds
    Player --> Map : bounds
```

`Circle` and `Hexagon` exist but are not used yet.

## Target

Names of classes that do not exist yet are placeholders. Based on `architecture.md` and `ROADMAP.md`.

```mermaid
classDiagram
    direction TB

    class Sprite {
        <<pygame>>
    }

    class Shape {
        <<interface>>
        collides_with(position, other)
    }
    class Circle
    class Rectangle
    class Hexagon

    class Player {
        position
        health
        shape
        weapons
        drive
        mobility
        update(dt)
        draw(screen, offset)
        take_damage(amount, source)
    }

    class CharacterDef {
        <<dataclass>>
        name
        base_stats
        start_equipment
        color
        shape
    }

    class Drive {
        <<Strategy>>
        move(player, dt)
    }
    class Legs
    class Wheels
    class Tracks
    class Hover

    class MobilityModule {
        <<Strategy>>
        activate(player)
    }

    class Enemy {
        position
        shape
        health
        collides_with(other)
        take_damage(amount, source)
        die()
    }
    class Bit {
        state
        timer
        weapons
    }
    class Byte

    class Weapon {
        owner
        targets
        cooldown
        damage
        range
        projectile_count
        update(dt)
    }
    class HomingWeapon
    class OrbitWeapon
    class AuraWeapon
    class LaserWeapon

    class Projectile {
        position
        shape
        damage
        source
        update(dt)
    }
    class Bullet
    class Wave

    class Stat {
        base
        modifiers
        value()
    }
    class Modifier {
        flat
        percent
        source
    }

    class EventBus {
        subscribe(event_type, handler)
        emit(event)
        process()
    }
    class Event {
        type
        data
    }
    class Trigger {
        event_type
        condition
        effect
        cooldown
    }

    class Map {
        position
        shape
        get_rect()
    }
    class Camera
    class Grid
    class Spawner

    Shape <|.. Circle
    Shape <|.. Rectangle
    Shape <|.. Hexagon

    Sprite <|-- Player
    Sprite <|-- Enemy
    Sprite <|-- Projectile
    Sprite <|-- Map
    Enemy <|-- Bit
    Enemy <|-- Byte
    Projectile <|-- Bullet
    Projectile <|-- Wave
    Weapon <|-- HomingWeapon
    Weapon <|-- OrbitWeapon
    Weapon <|-- AuraWeapon
    Weapon <|-- LaserWeapon
    Drive <|.. Legs
    Drive <|.. Wheels
    Drive <|.. Tracks
    Drive <|.. Hover

    Player *-- Shape : shape
    Enemy *-- Shape : shape
    Map *-- Rectangle : shape
    Projectile *-- Shape : shape
    Player ..> CharacterDef : built from
    Player o-- Weapon : weapons
    Player o-- Drive : drive
    Player o-- MobilityModule : mobility
    Bit o-- Weapon : wave
    Weapon ..> Projectile : creates
    Stat o-- Modifier
    Weapon --> Stat : stats
    Player --> Stat : stats
    EventBus o-- Trigger
    EventBus ..> Event : dispatches
    Enemy ..> EventBus : enemy_killed
    Player ..> EventBus : player_damaged
    Spawner ..> Enemy : creates
```
