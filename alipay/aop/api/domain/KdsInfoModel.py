#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KdsDeviceModel import KdsDeviceModel
from alipay.aop.api.domain.KdsPrinterModel import KdsPrinterModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KdsInfoModel(AlipayModel):
    delete_flag: Optional[str] = None
    device_list: Optional[List[KdsDeviceModel]] = None
    dinner_type: Optional[str] = None
    has_device: Optional[str] = None
    has_stall: Optional[str] = None
    kds_id: Optional[str] = None
    kds_name: Optional[str] = None
    kds_type: Optional[str] = None
    print_flag: Optional[str] = None
    printer_device_id: Optional[str] = None
    printer_list: Optional[List[KdsPrinterModel]] = None
    shop_id: Optional[str] = None
