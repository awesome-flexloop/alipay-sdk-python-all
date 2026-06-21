#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAssetVoucherTemplateInfoQuerybudgetModel(AlipayModel):
    is_real_time_data: Optional[str] = None
    mode: Optional[str] = None
    template_id_list: Optional[str] = None
