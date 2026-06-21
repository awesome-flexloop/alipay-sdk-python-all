#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AcChargePileRunTimeData import AcChargePileRunTimeData
from alipay.aop.api.domain.DcChargePileRunTimeData import DcChargePileRunTimeData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceEnergyDeviceSyncModel(AlipayModel):
    acc_pile_data_list: Optional[List[AcChargePileRunTimeData]] = None
    charge_device_type: Optional[str] = None
    data_list: Optional[str] = None
    data_type: Optional[str] = None
    dcc_pile_data_list: Optional[List[DcChargePileRunTimeData]] = None
    device_type: Optional[str] = None
    product_agreement_code: Optional[str] = None
    real_time: Optional[str] = None
    report_time: Optional[str] = None
