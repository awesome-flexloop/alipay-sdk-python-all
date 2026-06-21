#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContractTemplateOpenVO import ContractTemplateOpenVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetAuthEcsignUserwhitelistSaveModel(AlipayModel):
    back_type: Optional[str] = None
    back_url: Optional[str] = None
    binded_mobile: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    out_order_no: Optional[str] = None
    solution_code: Optional[str] = None
    template_vo_list: Optional[List[ContractTemplateOpenVO]] = None
    third_part_schema: Optional[str] = None
    user_name: Optional[str] = None
