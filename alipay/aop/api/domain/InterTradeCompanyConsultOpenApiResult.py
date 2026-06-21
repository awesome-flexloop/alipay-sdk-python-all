#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InterTradeCompanyConsultOpenApiResult(AlipayModel):
    belong_group: Optional[str] = None
    cid_list: Optional[str] = None
    mid_list: Optional[str] = None
    name: Optional[str] = None
    ou: Optional[str] = None
    pid_list: Optional[str] = None
    related_flag: Optional[str] = None
    uid_list: Optional[str] = None
