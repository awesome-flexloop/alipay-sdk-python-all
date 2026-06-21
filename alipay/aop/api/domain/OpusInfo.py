#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpusInfo(AlipayModel):
    display_weight: Optional[str] = None
    external_opus_id: Optional[str] = None
    media_id: Optional[str] = None
    media_type: Optional[str] = None
    media_url: Optional[str] = None
    opus_id: Optional[str] = None
    title: Optional[str] = None
