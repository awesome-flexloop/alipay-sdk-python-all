#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNopenModuleUnbindModel(AlipayModel):
    device_item_id: Optional[str] = None
    device_sn: Optional[str] = None
    item_id: Optional[str] = None
    mcu_id: Optional[str] = None
    regenerate_link: Optional[str] = None
    se_uuid: Optional[str] = None
    sn: Optional[str] = None
    supplier_id: Optional[str] = None
    template_code: Optional[str] = None
