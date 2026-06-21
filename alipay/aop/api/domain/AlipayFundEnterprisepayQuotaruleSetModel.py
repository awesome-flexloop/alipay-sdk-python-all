#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.JointAccountQuotaDTO import JointAccountQuotaDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundEnterprisepayQuotaruleSetModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    biz_scene: Optional[str] = None
    member_id: Optional[str] = None
    open_id: Optional[str] = None
    operation_type: Optional[str] = None
    product_code: Optional[str] = None
    quota_list: Optional[List[JointAccountQuotaDTO]] = None
