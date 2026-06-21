#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasInsuranceOpensearchQueryModel(AlipayModel):
    domain: Optional[str] = None
    include_sites: Optional[str] = None
    page_size: Optional[str] = None
    query: Optional[str] = None
    scene: Optional[str] = None
    search_mode: Optional[str] = None
