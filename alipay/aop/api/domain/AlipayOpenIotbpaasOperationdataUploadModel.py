#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OperationData import OperationData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotbpaasOperationdataUploadModel(AlipayModel):
    date: Optional[str] = None
    device_id: Optional[str] = None
    device_sn: Optional[str] = None
    operation_data_list: Optional[List[OperationData]] = None
    partner_id: Optional[str] = None
    shop_address: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    smid: Optional[str] = None
