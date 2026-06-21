#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasTagDistQueryModel(AlipayModel):
    show_type: Optional[str] = None
    tag_code: Optional[str] = None
    tag_version: Optional[str] = None
