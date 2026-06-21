#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentLiveLiveroomCreateModel(AlipayModel):
    alipay_advance_id: Optional[str] = None
    alipay_public_id: Optional[str] = None
    cover_url: Optional[str] = None
    cover_url_3_x_4: Optional[str] = None
    live_biz_scene: Optional[str] = None
    live_stream_url: Optional[str] = None
    live_title: Optional[str] = None
    out_live_id: Optional[str] = None
