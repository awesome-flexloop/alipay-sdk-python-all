#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SoundNodeInfo import SoundNodeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlbumSoundInfo(AlipayModel):
    duration: Optional[str] = None
    sample_duration: Optional[str] = None
    sound_brief: Optional[str] = None
    sound_cover_url: Optional[str] = None
    sound_digest_desc: Optional[str] = None
    sound_free: Optional[str] = None
    sound_id: Optional[str] = None
    sound_name: Optional[str] = None
    sound_node_list: Optional[List[SoundNodeInfo]] = None
    sound_operate_type: Optional[str] = None
    sound_order: Optional[str] = None
    sound_release_time: Optional[str] = None
    sound_tags: Optional[str] = None
    support_sample: Optional[str] = None
