#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InteOpAppInfo import InteOpAppInfo
from alipay.aop.api.domain.InteOpBusinessLicenseInfo import InteOpBusinessLicenseInfo
from alipay.aop.api.domain.InteOpHtmlFiveInfo import InteOpHtmlFiveInfo
from alipay.aop.api.domain.InteOpMerchantInfo import InteOpMerchantInfo
from alipay.aop.api.domain.InteOpMiniAppInfo import InteOpMiniAppInfo
from alipay.aop.api.domain.InteOpShopInfo import InteOpShopInfo
from alipay.aop.api.domain.InteOpSpecialLicenseInfo import InteOpSpecialLicenseInfo
from alipay.aop.api.domain.InteOpWebSiteInfo import InteOpWebSiteInfo
from alipay.aop.api.domain.ProductDetail import ProductDetail
from alipay.aop.api.domain.ProductPriceInfo import ProductPriceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpInteopProductCreateModel(AlipayModel):
    inteop_app_info: Optional[InteOpAppInfo] = None
    inteop_business_license_info: Optional[InteOpBusinessLicenseInfo] = None
    inteop_h_5_info: Optional[InteOpHtmlFiveInfo] = None
    inteop_merchant_info: Optional[InteOpMerchantInfo] = None
    inteop_mini_app_info: Optional[InteOpMiniAppInfo] = None
    inteop_order_no: Optional[str] = None
    inteop_product_details: Optional[List[ProductDetail]] = None
    inteop_product_price_details: Optional[List[ProductPriceInfo]] = None
    inteop_shop_info: Optional[InteOpShopInfo] = None
    inteop_special_license_info: Optional[InteOpSpecialLicenseInfo] = None
    inteop_special_license_infos: Optional[List[InteOpSpecialLicenseInfo]] = None
    inteop_web_site_info: Optional[InteOpWebSiteInfo] = None
    mcc_code: Optional[str] = None
    mobile_type: Optional[str] = None
    product_code: Optional[str] = None
    trade_scene: Optional[str] = None
