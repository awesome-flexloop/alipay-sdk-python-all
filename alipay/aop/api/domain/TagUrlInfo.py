#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TagUrlInfo(AlipayModel):
    nfc_url: Optional[str] = None
    route_url: Optional[str] = None
    tag_id: Optional[str] = None
    tag_sn: Optional[str] = None
