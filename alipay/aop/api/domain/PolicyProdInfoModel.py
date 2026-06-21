#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DutyResidueAmount import DutyResidueAmount
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PolicyProdInfoModel(AlipayModel):
    duty_residue_amount_list: Optional[List[DutyResidueAmount]] = None
    prod_name: Optional[str] = None
    prod_no: Optional[str] = None
