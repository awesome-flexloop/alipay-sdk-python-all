#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PassInfoOpenApiModel(AlipayModel):
    data_info: Optional[str] = None
    end_date: Optional[str] = None
    ext_info: Optional[str] = None
    gmt_create: Optional[str] = None
    item_id: Optional[str] = None
    logo_text: Optional[str] = None
    mechant_name: Optional[str] = None
    pass_id: Optional[str] = None
    second_logo_text: Optional[str] = None
    shop_id_list: Optional[str] = None
    start_date: Optional[str] = None
    status: Optional[str] = None
