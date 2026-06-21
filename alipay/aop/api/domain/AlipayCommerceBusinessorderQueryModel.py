#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceBusinessorderQueryModel(AlipayModel):
    begin_time: Optional[str] = None
    end_time: Optional[str] = None
    isv_appid: Optional[str] = None
    open_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    platform_type: Optional[str] = None
    status_list: Optional[str] = None
    user_id: Optional[str] = None
