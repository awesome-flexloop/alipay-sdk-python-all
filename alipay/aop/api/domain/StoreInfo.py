#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Appinfos import Appinfos
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StoreInfo(AlipayModel):
    alipay_brand_id: Optional[str] = None
    alipay_shop_id: Optional[str] = None
    app_infos: Optional[Appinfos] = None
    biz_code: Optional[str] = None
    biz_type: Optional[str] = None
    ext: Optional[str] = None
    fliggy_poi_id: Optional[str] = None
    mini_app_desc: Optional[str] = None
    mini_app_name: Optional[str] = None
    seller_id: Optional[str] = None
    seller_nick: Optional[str] = None
    store_id: Optional[str] = None
    store_status: Optional[str] = None
    sub_seller_id: Optional[str] = None
