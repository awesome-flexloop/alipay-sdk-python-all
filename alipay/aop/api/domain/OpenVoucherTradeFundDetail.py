#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenFundComponentDetailDTO import OpenFundComponentDetailDTO
from alipay.aop.api.domain.OpenFundInfo import OpenFundInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenVoucherTradeFundDetail(AlipayModel):
    amount: Optional[str] = None
    assets_code: Optional[str] = None
    biz_context: Optional[str] = None
    biz_ev_code: Optional[str] = None
    biz_pd_code: Optional[str] = None
    biz_type: Optional[str] = None
    cash: Optional[str] = None
    cnl_ev_code: Optional[str] = None
    cnl_no: Optional[str] = None
    cnl_pd_code: Optional[str] = None
    detail_id: Optional[str] = None
    detail_tag: Optional[str] = None
    ev_code: Optional[str] = None
    extend_info: Optional[str] = None
    fund_component_detail_list: Optional[List[OpenFundComponentDetailDTO]] = None
    fund_infos: Optional[List[OpenFundInfo]] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    item_ids: Optional[str] = None
    name: Optional[str] = None
    order_id: Optional[str] = None
    pd_code: Optional[str] = None
    product_code: Optional[str] = None
    status: Optional[str] = None
    template_id: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
    voucher_description: Optional[str] = None
    voucher_id: Optional[str] = None
