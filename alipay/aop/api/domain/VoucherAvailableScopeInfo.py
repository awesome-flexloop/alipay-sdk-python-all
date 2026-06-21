#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherAvailableAccountInfo import VoucherAvailableAccountInfo
from alipay.aop.api.domain.VoucherAvailableAppInfo import VoucherAvailableAppInfo
from alipay.aop.api.domain.VoucherAvailableGeographyScopeInfo import VoucherAvailableGeographyScopeInfo
from alipay.aop.api.domain.VoucherAvailableGoodsInfo import VoucherAvailableGoodsInfo
from alipay.aop.api.domain.VoucherAvailableItemInfo import VoucherAvailableItemInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherAvailableScopeInfo(AlipayModel):
    voucher_available_account_info: Optional[VoucherAvailableAccountInfo] = None
    voucher_available_app_info: Optional[VoucherAvailableAppInfo] = None
    voucher_available_geography_scope_info: Optional[VoucherAvailableGeographyScopeInfo] = None
    voucher_available_goods_info: Optional[VoucherAvailableGoodsInfo] = None
    voucher_available_item_info: Optional[VoucherAvailableItemInfo] = None
