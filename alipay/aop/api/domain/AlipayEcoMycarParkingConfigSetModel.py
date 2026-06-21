#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InterfaceInfoList import InterfaceInfoList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarParkingConfigSetModel(AlipayModel):
    account_no: Optional[str] = None
    interface_info_list: Optional[List[InterfaceInfoList]] = None
    merchant_logo: Optional[str] = None
    merchant_name: Optional[str] = None
    merchant_service_phone: Optional[str] = None
