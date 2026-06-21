#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommodityPublicExtInfos(AlipayModel):
    action_url: Optional[str] = None
    app_id: Optional[str] = None
    category_name: Optional[str] = None
    city_name: Optional[str] = None
    commodity_id: Optional[str] = None
    create_user_id: Optional[str] = None
    displayapp_id: Optional[str] = None
    displayapp_memo: Optional[str] = None
    displayapp_name: Optional[str] = None
    displayapp_status: Optional[str] = None
    displayapp_url: Optional[str] = None
    export_url: Optional[str] = None
    property_id: Optional[str] = None
