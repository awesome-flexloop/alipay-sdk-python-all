#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpTrademarkSecondClassCodeInfo import EpTrademarkSecondClassCodeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpTrademarkInfo(AlipayModel):
    address_cn: Optional[str] = None
    agent: Optional[str] = None
    announcement_date: Optional[str] = None
    announcement_issue: Optional[str] = None
    app_date: Optional[str] = None
    applicant_cn: Optional[str] = None
    category: Optional[str] = None
    intl_cls: Optional[str] = None
    jointly_owned_trademark: Optional[str] = None
    logo_oss_path: Optional[str] = None
    name: Optional[str] = None
    private_date_end: Optional[str] = None
    private_date_start: Optional[str] = None
    reg_date: Optional[str] = None
    reg_issue: Optional[str] = None
    reg_no: Optional[str] = None
    second_class_code: Optional[List[EpTrademarkSecondClassCodeInfo]] = None
    status: Optional[str] = None
