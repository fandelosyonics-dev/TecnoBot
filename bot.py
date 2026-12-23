require('dotenv').config();

const {
  Client,
  GatewayIntentBits,
  PermissionFlagsBits,
  EmbedBuilder
} = require('discord.js');

const commands = require('./commands');
const categories = require('./categories');
const fs = require('node:fs');
const path = require('node:path');

const configPath = path.join(process.cwd(), 'data', 'guilds.json');
fs.mkdirSync(path.dirname(configPath), { recursive: true });

function load() {
  try {
    return JSON.parse(fs.readFileSync(configPath, 'utf8'));
  } catch {
    return {};
  }
}

let config = load();

function save() {
  fs.writeFileSync(configPath, JSON.stringify(config, null, 2));
}

const client = new Client({
  intents: [
    GatewayIntentBits.Guilds,
    GatewayIntentBits.GuildMembers,
    GatewayIntentBits.GuildMessages,
    GatewayIntentBits.MessageContent
  ]
});

const pick = array => array[Math.floor(Math.random() * array.length)];

const answers = {
  rules: 'Consulta las reglas fijadas por la administración de este servidor.',
  support: 'Para recibir ayuda, contacta al equipo de moderación de este servidor.',
  tip: 'Consejo: usa un canal dedicado y fija la información importante.',
  mcguide: 'Java y Bedrock no siempre comparten compatibilidad. Confirma edición, versión e IP con la administración.',
  mcversions: 'La versión compatible depende del servidor. Revisa su anuncio o pregunta al equipo.',
  mccommands: 'Ejemplos: /spawn, /home, /tpa y /msg pueden existir en algunos servidores; dependen de sus plugins.',
  mclore: 'Consulta la guía oficial del juego o el libro de recetas; las recetas y efectos pueden variar por versión.',
  mcbiomes: 'Hay biomas de bosque, desierto, jungla, taiga, océano y muchos más. ¿Cuál explorarás?',
  mcmobs: 'El juego incluye criaturas pasivas, neutrales y hostiles. Prepárate antes de explorar de noche.',
  mcdimensions: 'Las dimensiones principales son Overworld, Nether y End.',
  mcredstone: 'Empieza con una palanca, polvo de redstone y una lámpara para probar señales.',
  mcvillages: 'Protege aldeanos y camas; revisa las mecánicas de la versión del servidor.',
  mcportals: 'El portal del Nether usa obsidiana; el tamaño y la ubicación afectan la conexión entre portales.',
  mcseed: 'En mundos propios, usa /seed si tienes permisos; en servidores consulta a la administración.',
  mccoords: 'Activa coordenadas en Bedrock o usa F3 en Java, si el servidor lo permite.',
  mcskin: 'Puedes cambiar tu skin desde el launcher o perfil oficial; evita páginas que pidan tu contraseña.',
  mcidea: () => pick([
    'Construye un faro junto al spawn.',
    'Haz una base dentro de una montaña.',
    'Diseña un mercado para aldeanos.',
    'Construye un puente entre dos biomas.'
  ]),
  mcrandom: () => pick([
    'Sobrevive una noche sin salir de una cueva.',
    'Reúne 3 tipos de madera antes del atardecer.',
    'Construye un refugio usando solo bloques del bioma.'
  ]),
  mcrecipe: 'Abre el libro de recetas dentro del juego; muestra recetas desbloqueadas según tus materiales.',
  mcgoal: () => pick([
    'Consigue hierro y fabrica un escudo.',
    'Explora una estructura nueva.',
    'Prepara una granja automática sencilla.'
  ]),
  mcpvp: 'Lleva comida, usa escudo cuando aplique y practica movimiento; respeta las reglas del servidor.',
  mcfarm: () => pick([
    'Prueba una granja de caña junto al agua.',
    'Crea un huerto iluminado y protegido.',
    'Diseña un corral con espacio y vallas.'
  ]),
  mcserverhelp: 'Comprueba IP, edición, versión y conexión. Si persiste, comparte el mensaje de error con la administración.',
  passwordtip: 'Usa una contraseña única y larga; nunca compartas tokens ni códigos de acceso.',
  translate: 'Puedes pegar el texto en un traductor de confianza; no compartas datos privados.',
  qr: 'Usa una herramienta de QR confiable y verifica el destino antes de escanear.',
  joke: () => pick([
    '¿Qué hace un pez en Minecraft? ¡Nada!',
    '¿Por qué el creeper no cuenta secretos? Porque explota la conversación.',
    '¿Qué bloque es el más educado? El de buenos modales.'
  ]),
  fact: () => pick([
    'Los pulpos tienen tres corazones.',
    'La miel puede ayudar a ralentizar caídas en Minecraft.',
    'Un día en Minecraft dura 20 minutos reales.'
  ]),
  quote: () => pick([
    'Paso a paso también se llega lejos.',
    'La práctica convierte lo difícil en familiar.',
    'Cada gran proyecto empieza con una idea.'
  ]),
  animal: () => pick(['ajolote', 'zorro', 'gato', 'loro', 'tortuga', 'lobo']),
  food: () => pick(['tacos', 'pizza', 'sushi', 'enchiladas', 'hamburguesa']),
  activity: () => pick([
    'Organiza una construcción cooperativa.',
    'Jueguen trivia por equipos.',
    'Hagan una noche de minijuegos.'
  ]),
  challenge: () => pick([
    'Comparte una recomendación de juego.',
    'Construye algo en 10 minutos.',
    'Adivina la canción con pistas.'
  ]),
  topic: () => pick([
    '¿Qué juego recomendarías y por qué?',
    '¿Qué lugar te gustaría visitar?',
    '¿Qué habilidad te gustaría aprender?'
  ]),
  trivia: () => pick([
    '¿Cuál es el planeta más grande del sistema solar? Júpiter.',
    '¿Cuántos lados tiene un hexágono? Seis.',
    '¿Cuál es el océano más grande? El Pacífico.'
  ]),
  truth: () => pick([
    '¿Qué juego nunca te cansas de jugar?',
    'Cuenta una habilidad que te gustaría dominar.',
    '¿Cuál fue tu mejor logro en un juego?'
  ]),
  meme: () => 'Idea: expectativa vs. realidad de una partida en equipo.',
  birthday: 'Puedes fijar un canal de cumpleaños y pedir que cada quien comparta voluntariamente su fecha.',
  levels: 'Los niveles requieren configurar un sistema/bot de niveles. Este proyecto no almacena actividad ni puntajes.',
  tickets: 'Para tickets privados hace falta configurar permisos/categorías y revisar cuidadosamente los accesos.',
  event: () => pick([
    'Torneo amistoso',
    'Noche de construcción',
    'Trivia por equipos',
    'Intercambio de recomendaciones'
  ]),
  welcome: 'Plantilla: ¡Bienvenido/a! Revisa las reglas y cuéntanos qué te gusta jugar.',
  goodbye: 'Plantilla: ¡Gracias por pasar! Aquí tendrás las puertas abiertas.',
  intro: 'Plantilla: Hola, soy ___. Me gustan ___ y conocí el servidor por ___.',
  mcactivity: () => pick([
    'Construcción por equipos en 20 minutos.',
    'Búsqueda del tesoro con pistas.',
    'Carrera amistosa de obstáculos.'
  ]),
  teamchallenge: () => pick([
    'Diseñen una base entre todos.',
    'Resuelvan una trivia en equipos.',
    'Hagan una captura de pantalla temática.'
  ])
};

function need(interaction, permission, message) {
  if (!interaction.memberPermissions?.has(permission)) {
    throw new Error(message);
  }
}

client.once('ready', () => {
  console.log(`Conectado como ${client.user.tag}`);
});

client.on('interactionCreate', async interaction => {
  if (interaction.isAutocomplete()) {
    if (
      interaction.commandName === 'configurar' &&
      interaction.options.getFocused(true).name === 'categoria'
    ) {
      const query = interaction.options.getFocused().value.toLowerCase();

      return interaction.respond(
        categories
          .filter(category => category.name.toLowerCase().includes(query))
          .slice(0, 25)
          .map(category => ({
            name: category.name,
            value: category.value
          }))
      );
    }

    return interaction.respond([]);
  }

  if (!interaction.isChatInputCommand()) return;

  const command = commands.find(item => item.name === interaction.commandName);
  if (!command) return;

  const guildId = interaction.guildId;

  try {
    if (command.action === 'config') {
      const chosen = categories.find(
        category => category.value === interaction.options.getString('categoria')
      );

      if (!chosen) {
        throw new Error('Elige una de las 100 categorías sugeridas por el autocompletado.');
      }

      config[guildId] = {
        category: chosen.value,
        mode: chosen.mode
      };

      save();

      const modeName =
        chosen.mode === 'all'
          ? 'mixto'
          : chosen.mode === 'minecraft'
            ? 'Minecraft'
            : 'comunidad';

      return interaction.reply(
        `Temática configurada: **\({chosen.name}**. Se activó el modo **\){modeName}**.`
      );
    }

    const mode = config[guildId]?.mode || 'all';

    if (command.mode !== 'all' && mode !== 'all' && command.mode !== mode) {
      return interaction.reply({
        content: `Este comando no está activo en el modo **${mode}**. Usa /configurar para cambiarlo.`,
        ephemeral: true
      });
    }

    const action = command.action;
    const text = interaction.options.getString('texto');

    if (action === 'help') {
      const available = commands.filter(
        item => item.mode === 'all' || mode === 'all' || item.mode === mode
      );

      return interaction.reply({
        content: `**Modo:** \({mode}. Comandos activos: **\){available.length}** de 100. Usa / y busca por categoría.`,
        ephemeral: true
      });
    }

    if (action === 'ping') {
      return interaction.reply(`Pong: ${client.ws.ping} ms`);
    }

    if (action === 'about') {
      return interaction.reply(
        'Bot multifunción de Discord con 100 comandos slash; configuración independiente por servidor.'
      );
    }

    if (action === 'mode') {
      const category = categories.find(
        item => item.value === config[guildId]?.category
      );

      return interaction.reply(
        `Temática: **\({category?.name || 'Comunidad general'}** · modo **\){mode}**.`
      );
    }

    if (action === 'guild' || action === 'members') {
      return interaction.reply(
        `**\({interaction.guild.name}** · \){interaction.guild.memberCount} miembros · creado <t:${Math.floor(interaction.guild.createdTimestamp / 1000)}:D>`
      );
    }

    if (action === 'channels') {
      const channels = interaction.guild.channels.cache
        .filter(channel => channel.isTextBased())
        .map(channel => `#${channel.name}`)
        .slice(0, 30)
        .join(', ');

      return interaction.reply(channels || 'No hay canales de texto visibles.');
    }

    if (action === 'roles') {
      const roles = interaction.guild.roles.cache
        .filter(role => role.id !== guildId)
        .map(role => role.name)
        .slice(0, 30)
        .join(', ');

      return interaction.reply(roles || 'No hay roles.');
    }

    if (action === 'user') {
      const user = interaction.options.getUser('miembro') || interaction.user;

      return interaction.reply({
        embeds: [
          new EmbedBuilder()
            .setTitle(user.tag)
            .setThumbnail(user.displayAvatarURL())
            .setDescription(
              `ID: \({user.id}\nCuenta creada: <t:\){Math.floor(user.createdTimestamp / 1000)}:D>`
            )
        ]
      });
    }

    if (action === 'avatar') {
      const user = interaction.options.getUser('miembro') || interaction.user;
      return interaction.reply(user.displayAvatarURL({ size: 1024 }));
    }

    if (action === 'emojis') {
      const emojis = interaction.guild.emojis.cache
        .map(emoji => emoji.toString())
        .slice(0, 50)
        .join(' ');

      return interaction.reply(emojis || 'Este servidor no tiene emojis personalizados.');
    }

    if (action === 'clear') {
      need(
        interaction,
        PermissionFlagsBits.ManageMessages,
        'Necesitas permiso Gestionar mensajes.'
      );

      const amount = interaction.options.getInteger('cantidad');
      const messages = await interaction.channel.bulkDelete(amount, true);

      return interaction.reply({
        content: `Eliminé ${messages.size} mensajes recientes.`,
        ephemeral: true
      });
    }

    if (['kick', 'ban', 'timeout', 'untimeout', 'warn'].includes(action)) {
      const member = interaction.options.getMember('miembro');
      const user = interaction.options.getUser('miembro');
      const reason =
        interaction.options.getString('motivo') || 'Sin motivo especificado';

      if (!member) {
        throw new Error('No pude encontrar a ese miembro en este servidor.');
      }

      const permissions = {
        kick: PermissionFlagsBits.KickMembers,
        ban: PermissionFlagsBits.BanMembers,
        timeout: PermissionFlagsBits.ModerateMembers,
        untimeout: PermissionFlagsBits.ModerateMembers,
        warn: PermissionFlagsBits.ModerateMembers
      };

      need(interaction, permissions[action], 'No tienes permisos para esa acción.');

      if (user.id === interaction.user.id || user.id === interaction.guild.ownerId) {
        throw new Error('No se puede aplicar esa acción a ese usuario.');
      }

      if (action === 'kick') {
        await member.kick(reason);
        return interaction.reply(`Expulsé a \({user.tag}. Motivo: \){reason}`);
      }

      if (action === 'ban') {
        await member.ban({ reason });
        return interaction.reply(`Baneé a \({user.tag}. Motivo: \){reason}`);
      }

      if (action === 'timeout') {
        const minutes = interaction.options.getInteger('minutos');
        await member.timeout(minutes * 60000, reason);

        return interaction.reply(
          `Timeout aplicado a \({user.tag} por \){minutes} min.`
        );
      }

      if (action === 'untimeout') {
        await member.timeout(null);
        return interaction.reply(`Quité el timeout de ${user.tag}.`);
      }

      await user
        .send(`Aviso de moderación en **\({interaction.guild.name}**: \){reason}`)
        .catch(() => {});

      return interaction.reply(
        `Aviso enviado a ${user.tag}; no se guarda un historial permanente.`
      );
    }

    if (action === 'poll' || action === 'quickpoll') {
      const question = text || '¿Sí o no?';
      const message = await interaction.reply({
        content: `📊 **${question}**`,
        fetchReply: true
      });

      await message.react('👍');
      await message.react('👎');
      return;
    }

    if (action === 'announce') {
      need(
        interaction,
        PermissionFlagsBits.ManageGuild,
        'Necesitas permiso Gestionar servidor.'
      );

      return interaction.reply({
        embeds: [
          new EmbedBuilder()
            .setTitle('📢 Anuncio')
            .setDescription(text)
            .setColor(0x5865F2)
        ]
      });
    }

    if (action === 'thread') {
      const thread = await interaction.channel.threads.create({
        name: interaction.options.getString('nombre'),
        autoArchiveDuration: 1440,
        reason: 'Creado mediante comando'
      });

      return interaction.reply(`Hilo creado: ${thread}`);
    }

    if (action === 'archive') {
      if (!interaction.channel.isThread()) {
        throw new Error('Usa este comando dentro de un hilo.');
      }

      await interaction.channel.setArchived(true);
      return interaction.reply({ content: 'Hilo archivado.', ephemeral: true });
    }

    if (action === 'pin' || action === 'unpin') {
      need(
        interaction,
        PermissionFlagsBits.ManageMessages,
        'Necesitas permiso Gestionar mensajes.'
      );

      const referencedMessage = interaction.channel.messages.cache.get(
        interaction.reference?.messageId
      );

      if (!referencedMessage) {
        throw new Error('Responde al mensaje que quieres fijar o desfijar.');
      }

      if (action === 'pin') {
        await referencedMessage.pin();
      } else {
        await referencedMessage.unpin();
      }

      return interaction.reply({
        content: action === 'pin' ? 'Mensaje fijado.' : 'Mensaje desfijado.',
        ephemeral: true
      });
    }

    if (action === 'invite') {
      const invite = await interaction.channel.createInvite({
        maxAge: 3600,
        maxUses: 1,
        reason: `Solicitado por ${interaction.user.tag}`
      });

      return interaction.reply({ content: invite.url, ephemeral: true });
    }

    if (action === 'mcstatus') {
      const host = interaction.options.getString('direccion');
      const edition = interaction.options.getString('edicion');
      const url = `https://api.mcstatus.io/v2/status/\({edition}/\){encodeURIComponent(host)}`;

      const response = await fetch(url, {
        signal: AbortSignal.timeout(10000)
      });

      if (!response.ok) {
        throw new Error(
          'El servicio de estado no respondió. Revisa la dirección e inténtalo más tarde.'
        );
      }

      const data = await response.json();

      if (!data.online) {
        return interaction.reply(
          `🔴 **${host}** aparece desconectado o no se pudo consultar.`
        );
      }

      const players = data.players?.online ?? 0;
      const maxPlayers = data.players?.max ?? '?';

      return interaction.reply(
        `🟢 **\({host}** está en línea · \){players}/\({maxPlayers} jugadores · \){data.version?.name_clean || 'versión no disponible'}`
      );
    }

    if (action === 'dice') {
      return interaction.reply(`🎲 Salió **${1 + Math.floor(Math.random() * 6)}**.`);
    }

    if (action === 'coin') {
      return interaction.reply(pick(['🪙 Cara', '🪙 Cruz']));
    }

    if (action === 'choose') {
      const options = (text || '')
        .split('|')
        .map(option => option.trim())
        .filter(Boolean);

      if (options.length < 2) {
        throw new Error('Escribe al menos dos opciones separadas por |');
      }

      return interaction.reply(`🎯 Elijo: **${pick(options)}**`);
    }

    if (action === 'number') {
      const min = interaction.options.getInteger('minimo');
      const max = interaction.options.getInteger('maximo');

      if (max < min || max - min > 1000000) {
        throw new Error('Rango inválido (máximo de 1,000,000).');
      }

      return interaction.reply(
        `🎲 ${Math.floor(Math.random() * (max - min + 1)) + min}`
      );
    }

    if (action === '8ball') {
      return interaction.reply(
        pick([
          'Sí, probablemente.',
          'No parece.',
          'Pregunta de nuevo más tarde.',
          'Las señales apuntan a que sí.',
          'Mejor no contar con ello.'
        ])
      );
    }

    if (action === 'date') {
      return interaction.reply(
        new Date().toLocaleString('es-MX', {
          timeZone: 'America/Ciudad_Juarez',
          dateStyle: 'full',
          timeStyle: 'short'
        })
      );
    }

    if (action === 'uppercase') {
      return interaction.reply(
        (text || 'Escribe texto en la opción texto.').toUpperCase().slice(0, 1900)
      );
    }

    if (action === 'lowercase') {
      return interaction.reply(
        (text || 'Escribe texto en la opción texto.').toLowerCase().slice(0, 1900)
      );
    }

    if (action === 'count') {
      const value = text || '';
      const wordCount = value.trim().split(/\s+/).filter(Boolean).length;

      return interaction.reply(
        `Caracteres: \({value.length} · Palabras: \){wordCount}`
      );
    }

    if (action === 'repeat') {
      return interaction.reply((text || '').slice(0, 300));
    }

    if (action === 'color') {
      const hex =
        '#' + Math.floor(Math.random() * 16777215).toString(16).padStart(6, '0');

      return interaction.reply(`Color aleatorio: **${hex}**`);
    }

    if (action === 'colorname') {
      return interaction.reply(
        pick(['rojo', 'azul', 'verde', 'morado', 'naranja', 'turquesa', 'dorado'])
      );
    }

    if (action === 'rps') {
      return interaction.reply(
        `✊📄✂️ La bot elige **${pick(['piedra', 'papel', 'tijera'])}**. ¡Te toca!`
      );
    }

    if (action === 'compat') {
      const score = Math.floor(Math.random() * 101);

      return interaction.reply(
        `💫 Compatibilidad ficticia con \({interaction.user}: **\){score}%** (solo por diversión).`
      );
    }

    if (action === 'calc') {
      if (!/^[\d\s()+\-*/.%]+$/.test(text)) {
        throw new Error('Configura DISCORD_TOKEN en .env');
}

client.login(process.env.DISCORD_TOKEN);
