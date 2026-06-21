#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BizParamKeyValue import BizParamKeyValue
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PassInstanceDetail(AlipayModel):
    biz_param_list: Optional[List[BizParamKeyValue]] = None
    channel_id: Optional[str] = None
    create_time: Optional[str] = None
    end_date: Optional[str] = None
    is_deleted: Optional[str] = None
    logo: Optional[str] = None
    logo_text: Optional[str] = None
    modify_time: Optional[str] = None
    pass_id: Optional[str] = None
    product: Optional[str] = None
    serial_number: Optional[str] = None
    start_date: Optional[str] = None
    status: Optional[str] = None
    strip: Optional[str] = None
    tpl_id: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
