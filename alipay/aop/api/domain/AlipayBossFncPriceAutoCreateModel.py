#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncPriceAutoCreateModel(AlipayModel):
    app_name: Optional[str] = None
    biz_unit_code: Optional[str] = None
    commodity_code: Optional[str] = None
    commodity_name: Optional[str] = None
    commodity_version: Optional[str] = None
    creator_id: Optional[str] = None
    creator_nm: Optional[str] = None
    gmt_invalid: Optional[str] = None
    gmt_valid: Optional[str] = None
    inst_id: Optional[str] = None
    memo: Optional[str] = None
    out_biz_no: Optional[str] = None
    price_name: Optional[str] = None
    price_origin: Optional[str] = None
    price_tpl_id: Optional[str] = None
    price_tpl_version: Optional[str] = None
    tnt_inst_id: Optional[str] = None
