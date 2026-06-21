#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitAmountInfo import BenefitAmountInfo
from alipay.aop.api.domain.BenefitDateInfo import BenefitDateInfo
from alipay.aop.api.domain.BenefitDisplayInfo import BenefitDisplayInfo
from alipay.aop.api.domain.BenefitSource import BenefitSource
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitDetailInfo(AlipayModel):
    benefit_amount_info: Optional[BenefitAmountInfo] = None
    benefit_date_info: Optional[BenefitDateInfo] = None
    benefit_display_info: Optional[BenefitDisplayInfo] = None
    benefit_id: Optional[str] = None
    benefit_operation_id: Optional[str] = None
    benefit_operation_time: Optional[str] = None
    benefit_source: Optional[BenefitSource] = None
    benefit_status: Optional[str] = None
    benefit_type: Optional[str] = None
    customer_id: Optional[str] = None
