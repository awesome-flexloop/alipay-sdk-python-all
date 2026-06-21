#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromiseDetail(AlipayModel):
    auth_status: Optional[str] = None
    create_time: Optional[str] = None
    end_time: Optional[str] = None
    final_time: Optional[str] = None
    finish_periods: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_logo: Optional[str] = None
    merchant_name: Optional[str] = None
    out_biz_no: Optional[str] = None
    period_type: Optional[str] = None
    promise_name: Optional[str] = None
    record_id: Optional[str] = None
    record_status: Optional[str] = None
    start_time: Optional[str] = None
    sub_record_status: Optional[str] = None
    sub_title: Optional[str] = None
    template_id: Optional[str] = None
    total_periods: Optional[str] = None
