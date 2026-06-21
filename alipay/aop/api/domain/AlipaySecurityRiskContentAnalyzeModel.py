#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskContentAnalyzeModel(AlipayModel):
    account_id: Optional[str] = None
    account_type: Optional[str] = None
    app_main_scene: Optional[str] = None
    app_main_scene_id: Optional[str] = None
    app_name: Optional[str] = None
    app_scene: Optional[str] = None
    app_scene_data_id: Optional[str] = None
    audio_urls: Optional[str] = None
    link_urls: Optional[str] = None
    picture_urls: Optional[str] = None
    publish_date: Optional[str] = None
    text: Optional[str] = None
    text_type: Optional[str] = None
    video_urls: Optional[str] = None
