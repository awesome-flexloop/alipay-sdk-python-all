#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityThirdpartyserviceCreateModel(AlipayModel):
    check_video_url: Optional[str] = None
    community_short_name: Optional[str] = None
    out_community_id: Optional[str] = None
    service_code: Optional[str] = None
    service_url: Optional[str] = None
