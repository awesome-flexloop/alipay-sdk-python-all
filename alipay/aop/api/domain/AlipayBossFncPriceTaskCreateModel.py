#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncPriceTaskCreateModel(AlipayModel):
    app_name: Optional[str] = None
    apply_detail: Optional[str] = None
    context: Optional[str] = None
    create_user: Optional[str] = None
    gmt_create: Optional[str] = None
    memo: Optional[str] = None
    out_biz_no: Optional[str] = None
    source: Optional[str] = None
    sub_type: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    type: Optional[str] = None
