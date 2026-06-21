#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundBailCollectionFinishModel(AlipayModel):
    agreement_no: Optional[str] = None
    extra_param: Optional[str] = None
    out_collection_no: Optional[str] = None
    principal_open_id: Optional[str] = None
    principal_user_id: Optional[str] = None
    product_code: Optional[str] = None
