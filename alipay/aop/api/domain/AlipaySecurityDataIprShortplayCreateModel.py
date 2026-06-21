#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AuthorizeLifeApp import AuthorizeLifeApp
from alipay.aop.api.domain.CopyrightMaterialFile import CopyrightMaterialFile
from alipay.aop.api.domain.ShortPlayFrameFile import ShortPlayFrameFile
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityDataIprShortplayCreateModel(AlipayModel):
    actor_role: Optional[str] = None
    art_video_type: Optional[str] = None
    authorize_end_date: Optional[str] = None
    authorize_life_app_list: Optional[List[AuthorizeLifeApp]] = None
    authorize_start_date: Optional[str] = None
    channel: Optional[str] = None
    content_summary: Optional[str] = None
    copyright_material_file_list: Optional[List[CopyrightMaterialFile]] = None
    copyright_owner: Optional[str] = None
    director: Optional[str] = None
    episode_count: Optional[str] = None
    external_short_play_id: Optional[str] = None
    filing_no: Optional[str] = None
    frame_file_list: Optional[List[ShortPlayFrameFile]] = None
    poster_file_id: Optional[str] = None
    release_date: Optional[str] = None
    release_flag: Optional[str] = None
    self_made_flag: Optional[str] = None
    short_play_name: Optional[str] = None
    total_duration_minute: Optional[str] = None
    urgent_flag: Optional[str] = None
