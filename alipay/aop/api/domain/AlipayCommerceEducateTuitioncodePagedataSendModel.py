#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TuitionOrderExtendParam import TuitionOrderExtendParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateTuitioncodePagedataSendModel(AlipayModel):
    alias_name: Optional[str] = None
    course_end_month: Optional[str] = None
    course_name: Optional[str] = None
    course_start_month: Optional[str] = None
    ext_info: Optional[str] = None
    ext_param: Optional[TuitionOrderExtendParam] = None
    logo: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_order_no: Optional[str] = None
    pay_amount: Optional[str] = None
    period: Optional[str] = None
    period_type: Optional[str] = None
    remark: Optional[str] = None
    smid: Optional[str] = None
    user_display_name: Optional[str] = None
