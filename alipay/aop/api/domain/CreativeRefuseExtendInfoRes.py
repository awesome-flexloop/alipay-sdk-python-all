#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreativeRefuseExtendInfoRes(AlipayModel):
    audit_refuse_reason_list: Optional[str] = None
    image_url_list: Optional[str] = None
