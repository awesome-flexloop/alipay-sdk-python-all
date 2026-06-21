#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SalesSolutionExt import SalesSolutionExt
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeviceExtAttribute(AlipayModel):
    accessory_sn: Optional[str] = None
    external_id: Optional[str] = None
    external_shop_id: Optional[str] = None
    isv_access_token: Optional[str] = None
    isv_device_version_tag: Optional[str] = None
    sales_entry_order_id: Optional[str] = None
    sales_order_id: Optional[str] = None
    sales_pre_order_id: Optional[str] = None
    sales_solution_ext: Optional[SalesSolutionExt] = None
    shop_name: Optional[str] = None
    shop_nick_name: Optional[str] = None
    solution_id: Optional[str] = None
    source: Optional[str] = None
    spi_app_id: Optional[str] = None
    terminal_bind_info: Optional[str] = None
