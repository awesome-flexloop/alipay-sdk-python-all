#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApeContentItem import ApeContentItem
from alipay.aop.api.domain.ApeDataItem import ApeDataItem
from alipay.aop.api.domain.ApeGenericItem import ApeGenericItem
from alipay.aop.api.domain.ApeRetailItem import ApeRetailItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalopUcdpApedataSyncModel(AlipayModel):
    content_list: Optional[List[ApeContentItem]] = None
    data_list: Optional[List[ApeDataItem]] = None
    data_type: Optional[str] = None
    generic_item_list: Optional[List[ApeGenericItem]] = None
    project_id: Optional[str] = None
    retail_item_list: Optional[List[ApeRetailItem]] = None
