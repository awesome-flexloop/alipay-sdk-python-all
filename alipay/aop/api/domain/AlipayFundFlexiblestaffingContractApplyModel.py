#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SignPrincipalDTO import SignPrincipalDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundFlexiblestaffingContractApplyModel(AlipayModel):
    apply_link_type: Optional[str] = None
    biz_scene: Optional[str] = None
    channel: Optional[str] = None
    contract_template_fields: Optional[str] = None
    expire_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    sign_principal: Optional[SignPrincipalDTO] = None
    solution_code: Optional[str] = None
