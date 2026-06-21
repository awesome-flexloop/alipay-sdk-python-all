#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasPromotionCpainfoCreateModel(AlipayModel):
    app_id: Optional[str] = None
    app_version: Optional[str] = None
    bundle_id: Optional[str] = None
    channel_id: Optional[str] = None
    debug: Optional[str] = None
    extend: Optional[str] = None
    idfa: Optional[str] = None
    ios_version: Optional[str] = None
    mac: Optional[str] = None
