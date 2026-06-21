#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateSceneUserSignModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_school_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    name: Optional[str] = None
    platform_channel: Optional[str] = None
    sub_channel: Optional[str] = None
    zim_id: Optional[str] = None
