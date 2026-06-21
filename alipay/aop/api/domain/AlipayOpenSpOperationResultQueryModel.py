#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpOperationResultQueryModel(AlipayModel):
    access_product_code: Optional[str] = None
    alipay_account: Optional[str] = None
    batch_no: Optional[str] = None
    isv_scene_permissions: Optional[str] = None
    merchant_no: Optional[str] = None
    operate_type: Optional[str] = None
