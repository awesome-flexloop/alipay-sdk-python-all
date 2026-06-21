#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BizSalaryOrder import BizSalaryOrder
from alipay.aop.api.domain.SalaryTransferInfo import SalaryTransferInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSalaryTransferApplyModel(AlipayModel):
    biz_salary_order: Optional[List[BizSalaryOrder]] = None
    biz_scene: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    transfer_info: Optional[SalaryTransferInfo] = None
