#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContract(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    contract_content: Optional[str] = None
    end_time: Optional[str] = None
    page_url: Optional[str] = None
    start_time: Optional[str] = None
    subscribe: Optional[str] = None
