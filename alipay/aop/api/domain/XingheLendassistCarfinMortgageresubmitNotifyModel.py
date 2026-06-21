#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AgreementFile import AgreementFile
from alipay.aop.api.domain.CarfinMortgageReceivedFile import CarfinMortgageReceivedFile
from alipay.aop.api.domain.CarfinMortgageVehicleInfo import CarfinMortgageVehicleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistCarfinMortgageresubmitNotifyModel(AlipayModel):
    agreement_file_list: Optional[List[AgreementFile]] = None
    apply_no: Optional[str] = None
    approve_file_list: Optional[List[CarfinMortgageReceivedFile]] = None
    lend_apply_no: Optional[str] = None
    mortgage_no: Optional[str] = None
    out_apply_no: Optional[str] = None
    out_lend_apply_no: Optional[str] = None
    vehicle_info: Optional[CarfinMortgageVehicleInfo] = None
