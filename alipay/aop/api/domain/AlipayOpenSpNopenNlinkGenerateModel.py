#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNopenNlinkGenerateModel(AlipayModel):
    device_ad_id: Optional[str] = None
    device_biz_tid: Optional[str] = None
    device_item_id: Optional[str] = None
    device_sn: Optional[str] = None
    item_id: Optional[str] = None
    mcu_id: Optional[str] = None
    n_link_template_code: Optional[str] = None
    se_uuid: Optional[str] = None
    sn: Optional[str] = None
    supplier_id: Optional[str] = None
