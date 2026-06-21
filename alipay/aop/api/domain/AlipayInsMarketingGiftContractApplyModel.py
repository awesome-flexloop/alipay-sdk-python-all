#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsApplyProductCoverageDTO import InsApplyProductCoverageDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsMarketingGiftContractApplyModel(AlipayModel):
    biz_data_for_bx_policy: Optional[str] = None
    channel: Optional[str] = None
    contract_no: Optional[str] = None
    entrance: Optional[str] = None
    gift_prod_code: Optional[str] = None
    ins_apply_product_coverage_dto: Optional[InsApplyProductCoverageDTO] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    relation_to_apply: Optional[str] = None
    relation_to_holder: Optional[str] = None
    right_no: Optional[str] = None
    source: Optional[str] = None
    user_id: Optional[str] = None
