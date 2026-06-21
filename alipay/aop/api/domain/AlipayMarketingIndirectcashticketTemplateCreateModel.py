#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingIndirectcashticketTemplateCreateModel(AlipayModel):
    amount: Optional[str] = None
    brand_name: Optional[str] = None
    extension_info: Optional[str] = None
    fund_account: Optional[str] = None
    group_code: Optional[str] = None
    memo: Optional[str] = None
    notify_uri: Optional[str] = None
    out_biz_no: Optional[str] = None
    publish_end_time: Optional[str] = None
    publish_start_time: Optional[str] = None
    redirect_uri: Optional[str] = None
    rule_conf: Optional[str] = None
    ticket_available_time: Optional[str] = None
    ticket_description: Optional[str] = None
    ticket_quantity: Optional[str] = None
    ticket_type: Optional[str] = None
    ticket_valid_period: Optional[str] = None
    total_amount: Optional[str] = None
