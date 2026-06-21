#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreateExtInfo import CreateExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpCreditlinkCollectCreateModel(AlipayModel):
    create_info: Optional[str] = None
    data_type: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
    ext_info: Optional[CreateExtInfo] = None
    merchant_request_id: Optional[str] = None
    product_code: Optional[str] = None
