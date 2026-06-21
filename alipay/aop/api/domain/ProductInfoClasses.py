#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FileInfoClasses import FileInfoClasses
from alipay.aop.api.domain.OnlineShopClasses import OnlineShopClasses
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductInfoClasses(AlipayModel):
    file_list: Optional[List[FileInfoClasses]] = None
    online_store_info_list: Optional[List[OnlineShopClasses]] = None
    product_description: Optional[str] = None
    product_name: Optional[str] = None
    service_url: Optional[str] = None
