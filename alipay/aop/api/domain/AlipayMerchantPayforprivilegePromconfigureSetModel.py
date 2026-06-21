#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantPayforprivilegePromconfigureSetModel(AlipayModel):
    enabled_shop_list: Optional[str] = None
    exclude_item_ids: Optional[str] = None
    out_biz_no: Optional[str] = None
    support_item_ids: Optional[str] = None
