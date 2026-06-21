#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OrderStatusData import OrderStatusData
from alipay.aop.api.domain.SearchOrderDetailDataBaseItems import SearchOrderDetailDataBaseItems
from alipay.aop.api.domain.SearchOrderDetailDataBrandItems import SearchOrderDetailDataBrandItems
from alipay.aop.api.domain.SearchOrderDetailDataServiceItems import SearchOrderDetailDataServiceItems
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchOrderDetailData(AlipayModel):
    access_type: Optional[str] = None
    app_category: Optional[str] = None
    app_icon: Optional[str] = None
    app_name: Optional[str] = None
    app_status: Optional[str] = None
    appid: Optional[str] = None
    base_order_status: Optional[OrderStatusData] = None
    biz_id: Optional[str] = None
    box_order_status: Optional[OrderStatusData] = None
    box_status: Optional[str] = None
    brand_template_id: Optional[str] = None
    brandbox_orderstatus: Optional[OrderStatusData] = None
    can_modify_keyword: Optional[str] = None
    describe: Optional[str] = None
    detail_base_items: Optional[SearchOrderDetailDataBaseItems] = None
    detail_brand_items: Optional[SearchOrderDetailDataBrandItems] = None
    detail_service_items: Optional[SearchOrderDetailDataServiceItems] = None
    final_status: Optional[str] = None
    gmtmodified: Optional[str] = None
    keyword_gmt_modified: Optional[str] = None
    online_time: Optional[str] = None
    operator_type: Optional[str] = None
    order_id: Optional[str] = None
    partner_type: Optional[str] = None
    reject_node: Optional[str] = None
    reject_reason: Optional[str] = None
    scene_code: Optional[str] = None
    scene_name: Optional[str] = None
    service_code: Optional[str] = None
    service_name: Optional[str] = None
    status: Optional[str] = None
    sub_service_code: Optional[str] = None
    template_id: Optional[str] = None
    template_name: Optional[str] = None
