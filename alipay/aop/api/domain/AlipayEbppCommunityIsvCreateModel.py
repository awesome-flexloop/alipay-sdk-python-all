#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityIsvCreateModel(AlipayModel):
    bill_link_url: Optional[str] = None
    billkey_query_mobile: Optional[str] = None
    isv_app_id: Optional[str] = None
    memo: Optional[str] = None
    name: Optional[str] = None
    pid: Optional[str] = None
    rake_back_acct: Optional[str] = None
    rake_back_acct_type: Optional[str] = None
    related_bd: Optional[str] = None
    scale: Optional[str] = None
    type: Optional[str] = None
