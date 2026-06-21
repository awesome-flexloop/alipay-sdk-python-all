#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemBenefit import ItemBenefit
from alipay.aop.api.domain.ItemFrequentQA import ItemFrequentQA
from alipay.aop.api.domain.ItemIntroduction import ItemIntroduction
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FlowItemInfo(AlipayModel):
    benefit_list: Optional[List[ItemBenefit]] = None
    cancel_note: Optional[str] = None
    detail: Optional[str] = None
    face: Optional[str] = None
    flow_type: Optional[str] = None
    frequent_qa_list: Optional[List[ItemFrequentQA]] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    introduction_list: Optional[List[ItemIntroduction]] = None
    isp: Optional[str] = None
    name: Optional[str] = None
    need_protocol: Optional[str] = None
    over_month: Optional[str] = None
    pay_type: Optional[str] = None
    period: Optional[str] = None
    persist: Optional[str] = None
    price: Optional[str] = None
    price_note: Optional[str] = None
    province: Optional[str] = None
    scope: Optional[str] = None
    sms_code_length: Optional[str] = None
    state: Optional[str] = None
    subscribe_limit: Optional[str] = None
    valid_time: Optional[str] = None
