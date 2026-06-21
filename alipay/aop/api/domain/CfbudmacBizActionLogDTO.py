#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CfbudmacBizActionLogDTO(AlipayModel):
    amount: Optional[str] = None
    biz_budget_apply_code: Optional[str] = None
    biz_budget_id: Optional[str] = None
    biz_name: Optional[str] = None
    biz_type: Optional[str] = None
    biz_uk_id: Optional[str] = None
    currency_code: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    modify_type: Optional[str] = None
