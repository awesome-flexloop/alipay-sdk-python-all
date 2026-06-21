#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpReportDataInfo import EpReportDataInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpDataReceiveModel(AlipayModel):
    data_info: Optional[List[EpReportDataInfo]] = None
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
    order_no: Optional[str] = None
    order_type: Optional[str] = None
