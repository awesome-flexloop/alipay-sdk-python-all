#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExternalContact import ExternalContact
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityPropertyCreateModel(AlipayModel):
    contacts: Optional[List[ExternalContact]] = None
    isv_short_name: Optional[str] = None
    logo: Optional[str] = None
    memo: Optional[str] = None
    name: Optional[str] = None
    pid: Optional[str] = None
    rich_text: Optional[str] = None
    scale: Optional[str] = None
    short_company_name: Optional[str] = None
