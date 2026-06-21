#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneInshealthserviceprodItemoperationrecordQueryModel(AlipayModel):
    ant_ser_prod_no: Optional[str] = None
    init_time_end: Optional[str] = None
    init_time_start: Optional[str] = None
    merchant_item_code: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    refresh_type_list: Optional[str] = None
    status_list: Optional[str] = None
