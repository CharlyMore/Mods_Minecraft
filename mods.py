mobs1 = [
    ("minecraft:zombie", "Spawner de Zombi"),
    ("minecraft:zombie_villager", "Spawner de Aldeano zombi"),
    ("minecraft:husk", "Spawner de Zombi momificado"),
    ("minecraft:drowned", "Spawner de Ahogado"),
    ("minecraft:skeleton", "Spawner de Esqueleto"),
    ("minecraft:stray", "Spawner de Esqueleto glacial"),
    ("minecraft:bogged", "Spawner de Bogged"),
    ("minecraft:parched", "Spawner de Parched"),
    ("minecraft:wither_skeleton", "Spawner de Esqueleto wither"),
    ("minecraft:creeper", "Spawner de Creeper"),
    ("minecraft:phantom", "Spawner de Fantasma"),
    ("minecraft:slime", "Spawner de Slime"),
    ("minecraft:witch", "Spawner de Bruja"),
    ("minecraft:silverfish", "Spawner de Lepisma"),
    ("minecraft:guardian", "Spawner de Guardián"),
    ("minecraft:elder_guardian", "Spawner de Guardián anciano"),
    ("minecraft:creaking", "Spawner de Creaking"),
    ("minecraft:warden", "Spawner de Warden"),
    ("minecraft:pillager", "Spawner de Saqueador"),
    ("minecraft:vindicator", "Spawner de Vindicador"),
    ("minecraft:evoker", "Spawner de Evocador"),
    ("minecraft:vex", "Spawner de Vex"),
    ("minecraft:ravager", "Spawner de Devastador"),
    ("minecraft:breeze", "Spawner de Breeze"),
    ("minecraft:blaze", "Spawner de Blaze"),
    ("minecraft:ghast", "Spawner de Ghast"),
    ("minecraft:magma_cube", "Spawner de Cubo de magma"),
    ("minecraft:hoglin", "Spawner de Hoglin"),
    ("minecraft:zoglin", "Spawner de Zoglin"),
    ("minecraft:piglin_brute", "Spawner de Piglin bruto"),
    ("minecraft:shulker", "Spawner de Shulker"),
    ("minecraft:endermite", "Spawner de Endermite"),
    ("minecraft:wither", "Spawner de Wither"),
    ("minecraft:spider", "Spawner de Araña"),
    ("minecraft:cave_spider", "Spawner de Araña de cueva"),
    ("minecraft:enderman", "Spawner de Enderman"),
    ("minecraft:piglin", "Spawner de Piglin"),
    ("minecraft:zombified_piglin", "Spawner de Piglin zombificado"),
]


mobs2 = [
    ("minecraft:allay", "Spawner de Allay"),
    ("minecraft:armadillo", "Spawner de Armadillo"),
    ("minecraft:axolotl", "Spawner de Ajolote"),
    ("minecraft:bat", "Spawner de Murciélago"),
    ("minecraft:bee", "Spawner de Abeja"),
    ("minecraft:camel", "Spawner de Camello"),
    ("minecraft:camel_husk", "Spawner de Camello momificado"),
    ("minecraft:cat", "Spawner de Gato"),
    ("minecraft:chicken", "Spawner de Pollo"),
    ("minecraft:cod", "Spawner de Bacalao"),
    ("minecraft:copper_golem", "Spawner de Gólem de cobre"),
    ("minecraft:cow", "Spawner de Vaca"),
    ("minecraft:dolphin", "Spawner de Delfín"),
    ("minecraft:donkey", "Spawner de Burro"),
    ("minecraft:fox", "Spawner de Zorro"),
    ("minecraft:frog", "Spawner de Rana"),
    ("minecraft:glow_squid", "Spawner de Calamar brillante"),
    ("minecraft:goat", "Spawner de Cabra"),
    ("minecraft:happy_ghast", "Spawner de Ghast feliz"),
    ("minecraft:horse", "Spawner de Caballo"),
    ("minecraft:iron_golem", "Spawner de Gólem de hierro"),
    ("minecraft:llama", "Spawner de Llama"),
    ("minecraft:mooshroom", "Spawner de Champiñaca"),
    ("minecraft:mule", "Spawner de Mula"),
    ("minecraft:nautilus", "Spawner de Nautilo"),
    ("minecraft:ocelot", "Spawner de Ocelote"),
    ("minecraft:panda", "Spawner de Panda"),
    ("minecraft:parrot", "Spawner de Loro"),
    ("minecraft:pig", "Spawner de Cerdo"),
    ("minecraft:polar_bear", "Spawner de Oso polar"),
    ("minecraft:pufferfish", "Spawner de Pez globo"),
    ("minecraft:rabbit", "Spawner de Conejo"),
    ("minecraft:salmon", "Spawner de Salmón"),
    ("minecraft:sheep", "Spawner de Oveja"),
    ("minecraft:skeleton_horse", "Spawner de Caballo esqueleto"),
    ("minecraft:sniffer", "Spawner de Sniffer"),
    ("minecraft:snow_golem", "Spawner de Gólem de nieve"),
    ("minecraft:squid", "Spawner de Calamar"),
    ("minecraft:strider", "Spawner de Lavagante"),
    ("minecraft:tadpole", "Spawner de Renacuajo"),
    ("minecraft:trader_llama", "Spawner de Llama de comerciante"),
    ("minecraft:tropical_fish", "Spawner de Pez tropical"),
    ("minecraft:turtle", "Spawner de Tortuga"),
    ("minecraft:villager", "Spawner de Aldeano"),
    ("minecraft:wandering_trader", "Spawner de Vendedor ambulante"),
    ("minecraft:wolf", "Spawner de Lobo"),
    ("minecraft:zombie_horse", "Spawner de Caballo zombi"),
]

while True:
    print("\n")
    print("==============================")
    print("Menu")
    print("1.Incio")
    print("2.Salir")
    print("==============================")
    option = input("Seleccione una opción: ")
    print("==============================")
    if option == "1":
        print("\n")
        print("******************************")
        print("Menu")
        print("1.Spawner de mobs hostiles")
        print("2.Spawner de mobs pasivos")
        print("Seleccione una opción:")
        print("******************************")
        Opc = input("Seleccione una opción:  1: Hostiles, 2: Pasivos): ")
        print("******************************")
        print("\n")


        # Mods Hostiles

        if Opc == "1":

            recipes1 = [
                f'{{maxUses:9999999,buy:{{id:"minecraft:diamond",count:1}},sell:{{id:"minecraft:spawner",count:1,components:{{"minecraft:block_entity_data":{{id:"minecraft:mob_spawner",SpawnData:{{entity:{{id:"{mob_id}"}}}}}},"minecraft:item_name":\'"{name}"\'}}}}}}'
                for mob_id, name in mobs1
            ]

            cmd1 = (
                '/summon minecraft:villager ~ ~1 ~ {Invulnerable:1b,PersistenceRequired:1b,NoAI:1b,'
                'CustomName:\'"Mercader de Spawners Hostiles"\',VillagerData:{profession:"minecraft:weaponsmith",level:5,type:"minecraft:plains"},'
                'Offers:{Recipes:[' + ",".join(recipes1) + ']}}'
            )

            
            print(cmd1)
            print("\n")

        # Mods Pasivos

        elif Opc == "2":
            recipes2 = [
                    f'{{maxUses:9999999,buy:{{id:"minecraft:diamond",count:1}},sell:{{id:"minecraft:spawner",count:1,components:{{"minecraft:block_entity_data":{{id:"minecraft:mob_spawner",SpawnData:{{entity:{{id:"{mob_id}"}}}}}},"minecraft:item_name":\'"{name}"\'}}}}}}'
                    for mob_id, name in mobs2
                ]

            cmd2 = (
                '/summon minecraft:villager ~ ~1 ~ {Invulnerable:1b,PersistenceRequired:1b,NoAI:1b,'
                'CustomName:\'"Mercader de Spawners Pasivos"\',VillagerData:{profession:"minecraft:weaponsmith",level:5,type:"minecraft:plains"},'
                'Offers:{Recipes:[' + ",".join(recipes2) + ']}}'
            )

            
            print(cmd2)
            print("\n")
    elif option.lower() == "2" or option.lower() == "salir":
        print("Saliendo del programa...")
        break