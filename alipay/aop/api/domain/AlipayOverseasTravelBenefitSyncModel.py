#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitCodeInfoDTO import BenefitCodeInfoDTO
from alipay.aop.api.domain.BenefitDeliveryInfoDTO import BenefitDeliveryInfoDTO
from alipay.aop.api.domain.BenefitDisplayInfoDTO import BenefitDisplayInfoDTO
from alipay.aop.api.domain.BenefitSendRuleDTO import BenefitSendRuleDTO
from alipay.aop.api.domain.BenefitUseRuleDTO import BenefitUseRuleDTO
from alipay.aop.api.domain.MerchantInfoDTO import MerchantInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelBenefitSyncModel(AlipayModel):
    benefit_code_info: Optional[BenefitCodeInfoDTO] = None
    benefit_delivery_info: Optional[BenefitDeliveryInfoDTO] = None
    benefit_display_info: Optional[BenefitDisplayInfoDTO] = None
    benefit_id: Optional[str] = None
    benefit_send_rule: Optional[BenefitSendRuleDTO] = None
    benefit_type: Optional[str] = None
    benefit_use_rule: Optional[BenefitUseRuleDTO] = None
    description: Optional[str] = None
    end_time: Optional[str] = None
    ext_info: Optional[str] = None
    merchant_info: Optional[MerchantInfoDTO] = None
    name: Optional[str] = None
    out_biz_no: Optional[str] = None
    source: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
