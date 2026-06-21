#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeviceRecordInfo import DeviceRecordInfo
from alipay.aop.api.domain.SalesSolutionExt import SalesSolutionExt
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderNsalesOrderCreateModel(AlipayModel):
    device_record_files: Optional[List[DeviceRecordInfo]] = None
    out_biz_no: Optional[str] = None
    sales_solution_ext: Optional[SalesSolutionExt] = None
    scene_code: Optional[str] = None
    solution_id: Optional[str] = None
    timeout_express: Optional[str] = None
