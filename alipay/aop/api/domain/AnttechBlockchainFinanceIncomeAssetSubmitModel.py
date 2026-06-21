#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RelatedParties import RelatedParties
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceIncomeAssetSubmitModel(AlipayModel):
    asset_out_no: Optional[str] = None
    biz_no: Optional[str] = None
    device_type: Optional[str] = None
    distribution_pro_no: Optional[str] = None
    material_brand: Optional[str] = None
    material_model_no: Optional[str] = None
    produce_date: Optional[str] = None
    prove_file_id: Optional[str] = None
    related_parties: Optional[List[RelatedParties]] = None
