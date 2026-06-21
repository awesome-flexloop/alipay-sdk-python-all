#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasOpensearchQueryModel(AlipayModel):
    domain: Optional[str] = None
    pagesize: Optional[str] = None
    query: Optional[str] = None
    scene: Optional[str] = None
    searchmode: Optional[str] = None
