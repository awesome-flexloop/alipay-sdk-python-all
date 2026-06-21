#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingSharetokenCreateModel(AlipayModel):
    biz_linked_id: Optional[str] = None
    biz_type: Optional[str] = None
    btn_left: Optional[str] = None
    btn_left_href: Optional[str] = None
    btn_right: Optional[str] = None
    btn_right_href: Optional[str] = None
    desc: Optional[str] = None
    icon: Optional[str] = None
    start_date: Optional[str] = None
    timeout: Optional[str] = None
    title: Optional[str] = None
