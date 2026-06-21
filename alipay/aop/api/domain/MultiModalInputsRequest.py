#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CurrentChatAudio import CurrentChatAudio
from alipay.aop.api.domain.CurrentChatAudios import CurrentChatAudios
from alipay.aop.api.domain.CurrentChatFile import CurrentChatFile
from alipay.aop.api.domain.CurrentChatFiles import CurrentChatFiles
from alipay.aop.api.domain.CurrentChatVideo import CurrentChatVideo
from alipay.aop.api.domain.CurrentChatVideos import CurrentChatVideos
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MultiModalInputsRequest(AlipayModel):
    current_chat_audio: Optional[CurrentChatAudio] = None
    current_chat_audios: Optional[CurrentChatAudios] = None
    current_chat_file: Optional[CurrentChatFile] = None
    current_chat_files: Optional[CurrentChatFiles] = None
    current_chat_video: Optional[CurrentChatVideo] = None
    current_chat_videos: Optional[CurrentChatVideos] = None
    images: Optional[str] = None
