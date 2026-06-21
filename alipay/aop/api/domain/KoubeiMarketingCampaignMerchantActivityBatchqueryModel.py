#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingCampaignMerchantActivityBatchqueryModel(AlipayModel):
    biz_scenes: Optional[str] = None
    out_request_no: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    shop_id: Optional[str] = None
